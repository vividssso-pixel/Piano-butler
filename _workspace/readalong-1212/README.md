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
- The other 25 open Learn chapters: the same scripts run on any chapter list (`align.py <root> K1,K2,...`).
- `transfer/` holds the two archives used to move files between the cloud and the Mac (not committed; can be
  removed with her yes).
