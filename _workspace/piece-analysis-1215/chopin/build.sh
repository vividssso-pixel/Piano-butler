#!/bin/sh
# build: engraving (chopin.ly -> PNG), MIDI (midi.ly), notes.json
set -e
cd "$(dirname "$0")"
LY=/usr/local/lib/python3.13/site-packages/lilypond-binaries/bin/lilypond
cat hdr.txt body.ly > chopin.ly
printf '%s\n' '\score { \new PianoStaff << \new Staff = "u" \rh \new Staff = "d" \lh >> \layout { } }' >> chopin.ly
{ echo '\include "articulate.ly"'; cat hdr.txt body.ly; cat midi-score.txt; } > midi.ly
$LY --png -dresolution=150 chopin.ly > compile.log 2>&1
$LY midi.ly > compile-midi.log 2>&1
python3 events.py midi.midi ev.json
python3 mknotes.py ev.json notes.json
