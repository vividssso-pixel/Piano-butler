#!/bin/bash
# Dollhouse: the metronome on its own for the site (her 12 Dec 18:12-18:29, Director's note 18:31).
# Puts the built and tested files in place and commits exactly these five paths. Stops if drills.src.html,
# drills.html, drills.app.js or practise.html changed since the test (md5), or if a built file is not the tested one.
# Run from the repo:  bash _workspace/dollhouse/metronome-site-1212/apply.sh
set -e
cd "$(git rev-parse --show-toplevel)"
D=_workspace/dollhouse/metronome-site-1212
m() { (md5 -q "$1" 2>/dev/null || md5sum "$1" | cut -d' ' -f1); }
chk() { [ "$(m "$1")" = "$2" ] || { echo "STOP: $1 is not the file this was tested on ($3)"; exit 1; }; }
chk drills.src.html 6a370ecd3fba817856b7d25a2b9d57db base; chk drills.html 6c90861e2e4c1d22e31f945738cdcfa8 base
chk drills.app.js dbf8446899e4980bb10343462c53e3e1 base; chk practise.html a0fe399d316274a1979dbdac47925e81 base
chk $D/built/drills.src.html b66b1d333bdde9773d1dc7c716b63ebf built; chk $D/built/drills.html e0ffc786bd0eb06690ef4025ed3bcb3a built
chk $D/built/drills.app.js 76cb72c7c98f9757dd5c02689f747340 built; chk $D/built/practise.html 0351fed492d66890e759b86b4c578878 built
chk $D/metronome.jpg c38cc3a6590fa9230a67c1bd82cfee47 picture
cp $D/built/drills.src.html $D/built/drills.html $D/built/drills.app.js $D/built/practise.html .
mkdir -p printables/img && cp $D/metronome.jpg printables/img/metronome.jpg
F="drills.src.html drills.html drills.app.js practise.html printables/img/metronome.jpg"
git status --short $F
git add $F
git commit -q -F - <<'MSG'
Dollhouse: the metronome on its own for the site (her 12 Dec 18:12-18:29): drills.html?tool=metronome&site=1 shows only the metronome under the site's head, with the count choices on the page (Click: woodblock, tick, beep; Voice: Female US, Female UK, Male, My voice with the recorder inline and the device-only line); English and Korean; same sound and voice stores as the app. practise.html: a Metronome card, hidden (data-held) until her look

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5DyNerEH3qDXxT9XBS
MSG
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
git log -1 --format='%h %s' | cut -c1-100
