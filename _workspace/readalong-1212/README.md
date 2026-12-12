# Read-along sweep, Learn S1-S6 (12 Dec 2026, nightly rooms run, Library)

Her 12 Dec 13:30-13:32 (idea queue, Learn S1 / Handbook p. 75, item 3): "some lines highlight in time and some not".

## What was measured
- Every spoken line of the Read & listen chapters S1-S6 (29 clips, 100 spoken lines; the same data feeds the Learn
  preview through `books/read/index-preview.html`) was force-aligned to its recording: `align.py` (PocketSphinx 5.1.1,
  en-us model; three words added by hand: semitone, minor's, Greensleeves). Result: `align.json`.
- The alignment was checked against an independent signal (`pausecheck.py`): 191 of 191 clear pauses (0.15 s or more)
  inside lines end where an aligned word starts.
- `analyse.py` compares the caption highlight (`sp`, phrase by phrase) with the aligned words.

## What was wrong (before the fix)
- **31 of 100 spoken lines had no caption highlight at all** (no `sp`): mostly Clara's lines and the Butler's short
  praise ("Excellent.", "Top marks."), plus five longer lines (S1 "A scale climbs…", S1 "Like a staircase…",
  S3 and S4 "Your little task for next time…", S5 "Every key signature names…", S6 "The outer ring…",
  S6 "Neighbours share…"). This is the "some lines and not others" she saw.
- **1 line highlighted about one second early**: S1 Example "Build F major", "Which note moves, and which way?" lit
  1.04 s before the words and "Pause." 0.83 s early.
- The other 67 lines: every phrase within 0.15 s of its first word (median 0.08 s early, the house offset).

## The fix
`fix_sp.py --write` changes only `sp` on those 32 lines, in both `books/read/index.html` and `index-preview.html`:
phrases split after . ! ? : and a space; the first phrase from the line's start; each later phrase 0.08 s before
its first word. The data block round-trips byte for byte; outside the data nothing changed; every other field of
every line and every other chapter is unchanged (checked by parsing old and new).

## Checks
- `check_read.py`: 87 chapters, 417 clips, no problems (before and after).
- Chromium, real playback from a local server with range requests: each of the 42 new or moved phrases sampled
  0.25 s after its start at 390 px (index-preview.html?embed=1, as Learn loads it) and 1280 px (index.html):
  84 of 84 show exactly the expected phrase marked; no page errors; no sideways scroll.
- Pictures: `Claude outputs/_nightly-1212j/for-her/`.

## Not done here
- The Clara line "It sounds like a secret knock on a door." also got its highlight; it goes when the two new lines
  are voiced (Handbook p. 75 rebuild with the January plan task).
- The page highlights ('mk') were not re-timed; `check_read.py` keeps them inside their lines.
- `transfer/` holds the two archives used to move files between the cloud and the Mac (not committed; can be
  removed with her yes).

# Second pass, the 25 open Learn chapters (B1-B3, P1-P10, T1-T12), same night

- `align.py` on 508 spoken lines (`align-open.json`): 505 aligned; 3 not (T7's hyphenated "ap-ple", "ba-na-na").
  Many music words had no dictionary entry and were given rough sounds, so the pause check matters more here:
  924 of 932 clear pauses end on an aligned word start (`pausecheck-open.txt`).
- Found: **159 of 508 lines had no caption highlight**; 29 lines had a phrase more than 0.3 s from its words.
- `plan.py` (gate: a new or moved phrase time is used only where a clear pause in the recording ends within 0.15 s of
  the aligned word) wrote `plan-open.json`, applied by `apply_plan.py` (stops unless every line's text, start and current
  `sp` are as planned): 156 lines gained phrase highlights, 3 a single whole-line highlight (gate not met or not
  aligned), 22 lines had phrases moved (their phrase cuts kept). `plan-open-report.txt` lists every move.
- Left as they are (listed for a later look, `plan-open-report.txt` HELD): P8 Example 6 line 3, T1 "The minim…",
  T12 "Polyrhythm…" (its first phrase starts at the same moment as the second, so "Polyrhythm:" never lights),
  T6 "Tickets, please!…", T10 "Anacrusis? …", T7 two hyphenated lines. B3 "D.S." lights "D." for only 0.28 s (as before).
- Checks: only `sp` changed, on 181 lines of these 25 chapters (parsed and compared, both files); `check_read.py`: no
  problems; Chromium real playback, every phrase of the 181 lines at 390 px in index-preview.html?embed=1 (241 probes:
  239 right, the 2 misses are the T12 and B3 points above) and the 22 moved lines at 1280 in index.html (72 probes,
  same 2); no page errors, no sideways scroll.
