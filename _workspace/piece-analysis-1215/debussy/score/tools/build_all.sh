#!/bin/bash
# Rebuild everything in score/ from m.ly (Mutopia) + our corrections.  Run from anywhere.
set -e
S=/home/claude/cdl/score; LP=$(python3 -c "import lilypond;print(lilypond.executable())")
cd $S; python3 tools/make_clair.py
python3 -c "
s=open('$S/work/body-raw.ly').read(); i=s.index('\\\\parallelMusic'); j=s.index('\\\\score'); open('$S/work/body.ly','w').write(s[i:j].rstrip()+'\n')"
python3 tools/pedal.py; python3 tools/build_ly.py
$LP -o out/clair clair.ly 2>&1 | grep -i "warn\|error" | grep -v "beam slope" || true
$LP -o out/clair-fromont-breaks clair-fromont-breaks.ly 2>&1 | grep -i "warn\|error" | grep -v "beam slope" || true
cd work; $LP -o clair-midi clair-midi.ly 2>&1 | grep -i "warn\|error" || true
python3 - <<'PY'
s=open('/home/claude/cdl/score/clair.ly').read(); i=s.rindex('\\layout {')
open('/home/claude/cdl/score/work/clair-check.ly','w').write(s[:i]+'\\midi { \\tempo 4. = 60 }\n  '+s[i:])
PY
$LP -dno-print-pages -o clair-check clair-check.ly 2>&1 | grep -i "error" || true
cd $S; python3 tools/make_notes.py; python3 tools/check_notes.py; python3 tools/make_tempo.py >/dev/null; python3 tools/make_rhythm.py >/dev/null
cd out; rm -f *.png check/*.png; pdftoppm -r 110 -png clair.pdf clair-p; pdftoppm -r 110 -png clair-fromont-breaks.pdf fromont-breaks-p
pdftoppm -r 150 -png clair-fromont-breaks.pdf hi-fromont-breaks-p; python3 ../tools/rolls.py; rm -f hi-fromont-breaks-p-*.png
python3 ../tools/midilist.py ../work/clair-midi.midi > ../work/clist.txt
echo built
