# Pronunciation sweep, part 1: the inventory (nightly rooms run, 16 Dec 2026)

Why: her 16 Dec 14:58 "아르페지오 발음이 아르페기오라고 하는데 버틀러도 이탈리안 발음 확인할 수 있지 않을까?"
(claude/director-queue-2026-12-16.md, "Pronunciation"). Part 1 finds every wrong word; **no audio was re-voiced** and no
product file changed. Part 2 (re-voicing, retiming captions and marks, check_read.py) is a run of its own.

## What was looked at
- Every spoken line of Read & listen, `books/read/index.html` (CH: 88 chapters, 1,434 lines), read 16 Dec 15:05 Sydney.
- Every Italian / French / German music word in them: the 119 words of the guide (45d8e11, `_workspace/reference-sheets-1214/content.py` SAY),
  audio.py's 52 IT_WORDS, onevoice.py's 8 TERMS and the other foreign words found in the lines' vocabulary (`terms.py`),
  plus composer and place names (asked for information only). 157 different words, 375 occurrences (plain "piano" and the
  English "fine" of L2 / L7 left out).
- Learn pages and the moving pictures (h1-moving-preview etc.) play these same Read & listen files, so they inherit every
  result. **Not looked at:** analysis/ (piece analyses, being built by another run today), characters-1215 (Mr Bach),
  the period-styles B1 audio and the Level books' story audio: part 2 runs the same scripts on them.

## How the voice path was PROVED (no guessing, no listening needed)
The same Kokoro model (kokoro-v1.0.onnx, voices-v1.0.bin) gives the same audio for the same input. For every one of the 194
lines that carry a word, `analyse.py` re-synthesised (a) each audio.py IT_WORDS term in the Italian voice (im_nicola for the
Butler and the men, if_sara for Clara and the women) and searched the line's recording for it, (b) the whole line in the
speaker's en-gb voice, (c) the whole line with onevoice.py's Italian phonemes. MFCC + DTW distance: an exact rebuild is
0.001-0.02; another voice or other phonemes 0.08-0.16 (`voicepath.json`). Result: 120 occurrences said by the Italian voice
(all right: espeak's Italian reading checked for each, e.g. sfortsˈando, ledʒːˈɛro), 12 by onevoice's Italian phonemes (right),
243 by the en-gb voice. For those, what was said is espeak en-gb's reading (`engb.json`), proved for every line but 11 (d
0.055-0.096, lines with small text fixes; no Italian-voice island in them either). 

## Result (inventory.csv: one row per occurrence, with chapter, clip file, start time, speaker, path, distances)
| | right / ok | soft | wrong |
|---|---|---|---|
| music words | 212 | 20 | **32** (21 words) |
| names | 85 | 5 | **21** (8 names) |

**wrong** = a sound or the stress is wrong in Italian AND in accepted English (e.g. arpeggio "ar-PEG-ee-oh", sforzando never:
it was always the Italian voice). **soft** = an accepted English form, not the guide's Italian (Ped said as a word ×7, Alberti
al-BUR-tee ×6, Für "FOO-er" ×4, quasi KWAY-zye, giocoso, affettuoso; names Walter, Erard, Henri). The full list of wrong words,
where each is and the proposed phonemes: `wrong-table.md`. Most are in E5-E7 (speed and mood words not in IT_WORDS:
grave, tempo giusto, l'istesso tempo, ritenuto, come prima, sempre, deciso, energico, alla marcia, con fuoco, dolente,
amabile, teneramente, semplice, scherzo, scherzando), B3 (Fine ×8, said as the English word), H1 (arpeggio, arpeggios),
O10 (appoggiatura), P4 / F3 / L5 (Frère Jacques said "FREER": these lines were voiced without audio.py's "Frair" fix);
names: Chopin ×9 (CHOP-in), Cristofori ×3, Debussy ×3, Liszt ×2, Bartolomeo, Domenico, Magdalena, Pachelbel.

## The respelling table (respell.py) for part 2
Phonemes in Kokoro's own set (every symbol checked against the tokenizer's vocab; all 43 synthesise). Italian words: Italian
IPA as onevoice.py does (the line stays in the speaker's voice: her 15 Dec "one voice per sentence"); arpeggio: the
Director's English ar-PEJ-ee-oh; names: accepted British English. A fresh reviewer checked verdicts and respellings
(fixed: decrescendo ʃʃ, scherzo closed e, Chopin British ʃˈɒpan, senza sordino wrong not soft, quasi soft, Frère, four
"heard as" spellings). Sample: `Claude outputs/_nightly-1216p/for-her/01-now-then-proposed.mp3` (the Butler: each word as
now, then as proposed; times in 01-index.txt).

## Part 2 (not done): re-voice only the lines in wrong-table.md
A respelling hook in audio.py (as onevoice.install: the term's phonemes put into the en-gb phoneme string), so new audio is
right first time; re-voice each listed line in its own voice; splice into its clip and shift later times, captions, word
spans and marks; `python3 _workspace/book-v3/check_read.py`; H1's moving picture re-timed (learn/h1-moving-preview.html).
Her ear on the sample first is the cheap check.

## Files
extract.py (lines from CH) · terms.py, find_terms.py (occ.json) · voicecheck.py, analyse.py (voicepath.json) · verdicts.py ·
respell.py · report.py (inventory.csv, wrong-table.md) · engb.json, itwords.json, say.json, guide.json, lines.json.
texts.json / where.py / where.json: a first try (find each line's text in the voice scripts: 73 of 220 found), not used.
Rerun: `python3 analyse.py && python3 report.py` in the cloud (needs the two model files under /tmp/claude-0/tts/; ~25 min).
