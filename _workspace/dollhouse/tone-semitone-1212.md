# Tone and semitone in the drills app (Dollhouse, 12 Dec 2026)

**Her instruction** (12 Dec 00:34 Sydney, relayed by the Director's note with her screenshot of the G major "Build the scale" drill): "이거 훌 하프 말고 톤 세미톤으로 통일해줘". The Handbook already says T = tone, S = semitone (p. 75), and so does Learn S1.

**State: built and checked, NOT yet in drills.src.html.** The nightly run's rule: no commit to a file the January plan task changed in the last 24 hours (bf199e4, 11 Dec 20:52 Sydney), and her instruction reached the run only inside the fire note. So the change is one script, tested on a copy:

    bash _workspace/dollhouse/tone-semitone-1212/apply.sh

It checks drills.src.html is still the tested file (md5 911bdf05…), applies `transform.py`, checks the result (md5 6a370ecd…), compiles (`node --stack-size=8000 --max-old-space-size=3400 tools/precompile.js`), and commits drills.src.html, drills.html and drills.app.js. A run after 12 Dec 20:52 Sydney may run it too.

## What changes (English only)
Counts from `tone-semitone-1212/rules-applied.txt`; every changed line, old and new, in `tone-semitone-1212/changes-by-line.txt` (357 lines).
| Old | New | Where |
|---|---|---|
| half step / half steps / Half step | semitone / semitones / Semitone | 314 places: instructions, feedback, hints, teacher notes, book pages, the tones chapter, Scales, chords, intervals, key signatures |
| whole step / whole steps / Whole step | tone / tones / Tone | 75 places |
| step labels under the keys "whole … half" | "tone … semitone" | Build the scale (her screenshot), the scales map, the tones chapter drawings (t('half','반') → t('semitone','반') etc.) |
| "whole, whole, half, whole, whole, whole, half" | "tone, tone, semitone, tone, tone, tone, semitone" | 19 recipe lines (capitals kept) + the teacher answer built from SSC_STEPS |
| Whole or half? / Half or whole? / Half step or whole step? | Tone or semitone? / Semitone or tone? | level names (scales 1, tones 1, clock 21), their Korean lookup keys, book titles, the Handbook data |
| Where is the half step? | Where is the semitone? | scales level 2 |
| Whole step / Half step (buttons) | Tone / Semitone | scales level 1, tones level 1 |
| circle words "whole" / "half" on book pages | "tone" / "semitone" | Scales workbook (sdyCircle and the steps rows; their row 14 → 12 px so "semitone" fits) |
| H / W letters (answers, "write H … or W …") | S / T | tones workbook p. 4 and its answer key (display only; state keeps 'H'/'W') |
| "All half" | "All semitones" | Build-a-scale toy |
| pairs said twice: "a half step (a semitone)", "Half step · semitone", "1 semitone (half step)", "T = tone (whole step). S = semitone (half step).", "A half step: a semitone", "Half step = semitone", "Its other name is a half step." | one name: "a semitone", "Semitone", "1 semitone", "T = tone. S = semitone.", "A semitone", "Semitone", (sentence ends at "semitone.") | tones chapter, Reference, Scale finder notes, Ear training labels |
| "Its other name is a semitone (semi means half)." | "(Semi means half.)" | tones chapter, step 1 |
| glossary row: Semitone · half step · S · 1 key | Semitone · the very next key · S · 1 key (and Tone · two semitones · T · 2 keys) | Reference |
| teacher note "The book teaches both pairs of names … either is right." | "The app says semitone and tone (S and T), as the Handbook does; a student who says half step and whole step means the same." | tones chapter teacher page |
| "three whole tones" (tritone) | "three tones" | intervals |
| the build drill's step-word row, English | 13 → 12 px, gap 3 → 2 px | so "tone tone semitone tone tone tone semitone" stays on one line in Learn's drill window (Korean size unchanged) |

## Left on purpose
- **Korean text**: unchanged (온 / 반, 온음 / 반음). Checked: on all 357 changed lines the Korean characters are identical before and after.
- **Code**: identifiers, data keys ('half'/'whole' values, SSC_STEPS, 'H'/'W' state), drill ids and URLs (`half-step`, `tones`), level numbers, localStorage keys. Saved progress and Learn's links keep working.
- **Comments** in the source (`// … half step …`): not shown to anyone.
- **Search aliases**: "half step", "whole step" stay in the search index (lines `en: ["semitone", "semitones", "half step", …]` and the `'tones': '… half step whole step …'` keywords), so a reader who searches the American words still finds the room.
- **Whole-tone scale / whole tone (tonal world)**: the scale’s name, not a step (25 places).
- **"tone-and-a-half step"** (harmonic minor builder blurb and feedback): already British; "tone and a half (T½)" elsewhere untouched.
- Non-step words: whole note/rest, half a beat, half cadence, Half-diminished, whole string, "Watch for an H" (the alphabet), etc.
- Five pairs the tautology check lists are fine as they read ("a semitone up and a semitone down", "a tone and a semitone, 3 semitones").

## Checked (12 Dec 00:45-01:05 Sydney)
- The unchanged source compiles byte for byte to the committed drills.html / drills.app.js first; then the changed copy compiles (v=f9895f2a55).
- Chromium 390 px (React 18.2.0 from npm in place of the CDN), no page errors, no sideways scroll: scales level 3 Build the scale (labels "tone tone semitone tone tone tone semitone"), scales level 1 (Tone / Semitone buttons), tones drill level 1, the Scale finder (G), Learn `learn/s1-preview.html`'s drill window (one line), and the same scales drill in Korean (온 온 반 온 온 온 반, unchanged). Scales workbook page at A4 width.
- Pictures: `Claude outputs/_nightly-1212a/for-her/` (1-7).

## For other rooms (not changed here)
- Library: learn/*.html carry "half step" in one place only (a story line, "… half steps move, and it starts to rain." ×3, in learn/s2.html; grep 12 Dec). The Library may bring it in line; the drills Learn embeds change by themselves after apply.
