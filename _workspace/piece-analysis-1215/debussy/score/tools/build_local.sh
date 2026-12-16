#!/bin/bash
# Rebuild score/ from work/body.ly (no Mutopia step) on any machine with lilypond on PATH.
# The cloud chain (build_all.sh) starts one step earlier, from Mutopia m.ly via make_clair.py;
# every correction made since is ALSO in make_clair.py, so both chains give the same body.ly.
set -e
S="$(cd "$(dirname "$0")/.." && pwd)"; export CDL_SCORE="$S"
LP=${LILYPOND:-lilypond}
cd "$S"
python3 tools/pedal.py; python3 tools/build_ly.py
$LP -s -o out/clair clair.ly 2>&1 | grep -i "error" || true
$LP -s -o out/clair-fromont-breaks clair-fromont-breaks.ly 2>&1 | grep -i "error" || true
cd work; $LP -s -o clair-midi clair-midi.ly 2>&1 | grep -i "error" || true
python3 - <<'PY'
import os
S=os.environ['CDL_SCORE']
s=open(S+'/clair.ly').read(); i=s.rindex('\\layout {')
open(S+'/work/clair-check.ly','w').write(s[:i]+'\\midi { \\tempo 4. = 60 }\n  '+s[i:])
PY
$LP -s -dno-print-pages -o clair-check clair-check.ly 2>&1 | grep -i "error" || true
cd "$S"; python3 tools/make_notes.py; python3 tools/check_notes.py; python3 tools/make_tempo.py >/dev/null; python3 tools/make_rhythm.py >/dev/null
python3 tools/midilist.py work/clair-midi.midi > work/clist.txt
echo built
