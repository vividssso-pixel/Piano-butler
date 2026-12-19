# The King and the Queen on Für Elise: two clips, a SAMPLE for her ear (nightly run, 19 Dec 2026)

Order: claude/director-queue-2026-12-18.md item 6; rules: claude/decision-humour-tone-2026-12-19.md, claude/decision-scene-goal-rule-2026-12-16.md.
On the analysis page since d53dc34 (a button to play, the words as text).

| Clip | Goal | Length |
|---|---|---|
| 1-whose-tune.mp3 | Two hands make one tune: the left hand starts it, the right hand finishes it (bars 2-4) | 37 s |
| 2-one-note.mp3 | In bars 60-63 the chords change above one low A that stays the same | 35 s |

- Voices: the book's own Queen, King and Butler (book-v3/audio.py), no new character. Turns: characters-1218/turns.py; measured gaps .37-.44 s, quick answers .18-.21 s, before the last line .29-.31 s.
- Music: piece-analysis-1215/elise/notes.json with the site's piano samples, 126 quavers a minute, as the page.
- Build: kokoro-v1.0.onnx and voices-v1.0.bin (GitHub, thewh1teagle/kokoro-onnx, model-files-v1.0) in /tmp/claude-0/tts, audio.py and turns.py in one folder;
  `build_clips.py <that folder> <elise/notes.json> <audio/piano> .`, then `make_sample.py` (sample.html, one file with the sound inside; not in git).
- clips.json has every note's time, bar and id, so the page can light the score while the clip plays.

The endings were rewritten on 19 Dec, evening (her rule: end on the laugh), and both clips are on the page now; the new lines were not read again by the reviewer.

Checked: a fresh reviewer (script and notes, no sound) found every music fact true, no blocker; funny 4 / 5 and 3.5 / 5; the three lines it proposed and "one tune" for
"one line" went in after it and were not reviewed again. t-sample.js ALL OK (320 / 390 / 1280; both clips played through, every line lit once).
Not checked: anyone's ear, Safari, a real phone. Asked for about 30 s each: the music takes 9 s of each clip. The low A also sounds under new bass notes from bar 64, so clip 2 stops at bar 63.
