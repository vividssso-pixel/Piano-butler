# Does each phrase start on its own first melody note? (check only, 19 Dec 2026; her 08:19-08:20; Director queue item 4)

Read from the note tables the pages play (notes.json) and the piece / phrase lists. Nothing on the pages was changed by this check.

| Piece | Phrases | Starts inside a bar now | Result |
|---|---|---|---|
| Mozart, Rondo K. 545 (practice, 18) | 1-3, 4-7, 11-15 … | yes: the upbeat of one crotchet beat (beat 2 of the bar before) is cut off and given to its own phrase | right |
| Debussy, Clair de lune (20) | all | no need: each starts at a bar line, its first notes after the beat | right |
| Mozart, Minuet K. 2 (6) | all | no need: every phrase starts on beat 1 | right |
| Hot Cross Buns (4 lines) | all | no need | right |
| Burgmüller, L'arabesque (8) | all start at a bar line | no | right, one to look at: piece 4 (bar 16) has one quaver A before it (bar 15, last half beat) |
| **Beethoven, Für Elise (18)** | **only piece 1 has its upbeat** | no: every other piece starts at a bar line | **8 pieces start late** (below) |

Für Elise, upbeats that now sit at the end of the piece before (counts in quaver beats, three in a bar):

| Piece | Starts now | Should start | Upbeat | Length |
|---|---|---|---|---|
| 2 The answer comes home | bar 5, beat 1 | bar 4, beat 3 | E D♯ | 1 beat |
| 3 A brighter step down | bar 9, beat 1 | bar 8 (second ending), the "+" of 2 | B C D | 1½ beats |
| 5 The tune comes home | bar 15, beat 1 | bar 14, beat 3 (the E-D♯ rocking starts earlier; the tune's own two notes are on 3) | E D♯ | 1 beat |
| 10 The tune again | bar 38, beat 1 | bar 37, beat 3 (same note) | E D♯ | 1 beat |
| 11 Brighter, and up on E | bar 46, beat 1 | bar 45, the "+" of 2 | B C D | 1½ beats |
| 12 Home once more | bar 52, beat 1 | bar 51, beat 3 | E D♯ | 1 beat |
| 17 One more bright moment | bar 90, beat 1 | bar 89, the "+" of 2 | B C D | 1½ beats |
| 18 The quiet end | bar 96, beat 1 | bar 95, beat 3 | E D♯ | 1 beat |

Not upbeats: piece 4 (E D C in bar 11 ends the step-down pattern), 13-16 (a held bass, a chord, a run that lands).
Piece 6 (bar 23): the three chords in bar 22 (second ending) lead into F major; either reading works.

**To fix it** the short pages' engraving must draw part of a bar at the start and the end of a strip (engrave.py draws whole bars only), and `lib.py` must
play and count from inside a bar. The long pages do this already. One job for one run; then look at every cut.

**Done, 19 Dec 2026 evening (nightly run):** all 8 pieces of Für Elise now start on their own upbeat, on the analysis and the practice page; `elise/score.py` CUT, MODEL.md section 9b.
