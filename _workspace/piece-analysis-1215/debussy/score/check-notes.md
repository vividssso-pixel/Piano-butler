# How notes.json was made and checked

## Made
1. `work/clair-midi.ly` = the same music as `clair.ly` (generated from the same `work/body.ly` by `tools/build_ly.py`), with a MIDI block that writes **one track per LilyPond voice** (Staff_performer moved into Voice). Voices: upper staff "red" (RH upper), "green" (RH lower); lower staff "blue" (LH upper), "grey" (LH lower). LilyPond 2.25.12 in the cloud.
2. `tools/make_notes.py` reads the MIDI (ties already joined by LilyPond, lengths = written lengths, grace note in b18 as LilyPond times it) and writes `[beat, length, midi, loudness, hand]`, beat and length in dotted crotchets (bar 1 beat 0 = 0.0; bar n starts at 3(n-1)).
3. **Hand** = the voice's hand: red/green = 0 (right), blue/grey = 1 (left). The cross-staff notes (`\cu`) in the arpeggio bars stay in the LH voice: Fromont draws each arpeggio group as one beam from the lower staff with no "m.d.", so the **left hand** plays them, also the notes printed in the upper staff (bars 27-36, 37-42, 49-58, 66-71). b17's B♭2 is in the RH voice: Fromont prints "m.d.".
4. **One key, one note**: where two voices have the same pitch at the same moment (shared note heads), one note is kept (71 cases, listed in `work/dedupe-log.txt`): same hand -> the longer note; different hands -> RH (the melody note shares the LH arpeggio's head: b28 A♭4, b30 G4, b36 G♯5, b39 C♯7), except b1 F4-A♭4 -> LH (the LH holds it; the RH beam only draws it). Also dropped: the hidden LH A♭6 in b51 (Mutopia's invisible slur end point, never played).
5. **Loudness** 0-1 from the printed dynamics, our mapping (LilyPond only sends a dynamic to the voice it is written in, so we map it ourselves): pp 0.30, ppp 0.22, p 0.40, f 0.80; hairpins and "cresc./dim./peu à peu cresc./più cresc./dim. molto/morendo" as straight ramps between those levels (b13 <, b14 >, 19-24 up to 0.62, 25-26 down to 0.36, 29 <, 35-40 up to 0.78, 41 f, 42 dim., 66-72 down to 0.12). Then RH upper voice (melody) +0.06, RH lower voice -0.03, LH upper (arpeggios, chords) -0.04. Range used: 0.10-0.86. The ramp points are in `tools/make_notes.py`.

Result: 1493 notes (RH 644, LH 849).

## Checked
**A. Automatic, every bar.** `work/clair-check.ly` = `clair.ly` itself (the engraving file) with a plain LilyPond `\midi` block added: a second, independent route through LilyPond (staff tracks, no voice split, no dedupe). `tools/check_notes.py` compares the set of (onset, pitch) in that MIDI with `notes.json`, bar by bar. Result (`work/check-counts.txt`): **72 of 72 bars match**, 1493 = 1493; nothing in the engraving is missing from notes.json and nothing extra is in notes.json.

**B. Against Fromont and Mutopia, every bar.** `work/clist.txt` (our MIDI listed by bar, voice, onset/length/pitch) was diffed with `work/mlist.txt` (Mutopia's). The only differences are the corrections in `sources-diff.md` (b9, b13-14, b18, b20 spelling only, b39-40, b50, b51 hidden note, b53-55, b59, b64; the voice-track renumbering).

**C. By eye.** `out/check/sysNN-barsAA-BB.png`: each of the 29 Fromont systems engraved from `clair-fromont-breaks.ly`, with a piano roll of `notes.json` for the same bars under it (coral = RH, navy = LH, bar lines and big beats marked). All 29 made; looked at closely: systems 3 (b8-11), 6 (b18-20), 13 (b35-36), 20 (b49-50), 25 (b59-61), 29 (b70-72); every note in the roll has its note in the engraving, lengths follow ties, the b59 bass is held, the b9 F3-A♭3 sounds once (LH).

Rebuild everything: `tools/build_all.sh`.
