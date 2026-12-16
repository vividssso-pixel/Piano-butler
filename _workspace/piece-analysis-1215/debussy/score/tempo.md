# Tempo: our reading

Debussy gave **no metronome mark** in the Fromont first edition (checked). The words are his; every number below is **our reading**, not a fact from a source.

- Beat = big beat (dotted crotchet). 216 beats (72 bars x 3).
- `tempo.json`: `base_bpm` 42 and a map [beat, seconds] at every beat, always rising. Whole piece about 5 min 3 s.
- `tempo-steady.json`: the same base, 42 beats a minute, no rubato (for the "steady count" layer). 308.6 s.

| bars | Debussy's word | what we do (plain words) | about, beats a minute |
|---|---|---|---|
| 1-14 | Andante très expressif | Walking slowly, singing. We breathe a little at the ends of phrases (bars 2, 4, 6, 8, 10, 12) and more at 8 and 14. | 42 (41 with the breaths) |
| 15-18 | Tempo rubato | A little freer: slightly forward in 15, back a little at the end of 16 and 18. | 43-44 |
| 19-24 | peu à peu cresc. et animé | "Little by little louder and livelier": we get faster bit by bit. | 44 → 54 |
| 25-26 | dim. molto | The high point. We stretch it: wider on bar 25, then slower and softer into 27. | 48 → 42 |
| 27-36 | un poco mosso | "A little moving": the flowing arpeggios, a bit faster. Small breaths every two bars. | 52-54 |
| 37-40 | En animant, più cresc. | "Getting livelier", louder. | 56 → 60 |
| 41-42 | (f, then dim.) | The second high point: we lean on bar 41, then slow down while it gets softer. | 52 → 46 |
| 43-50 | Calmato | Calm again. Breaths at 44, 46, 48; slowing into 51. | 44 → 39 |
| 51-58 | a Tempo 1° | Back to the first speed. Breaths at 52, 54, 56; a longer one at 58. | 42 |
| 59-65 | (pp) | Same, slowing a little at 64-65. | 42 → 37 |
| 66-72 | morendo jusqu'à la fin | "Dying away to the end": slower and slower; the last chord held long. | 40 → 28 |

Give-and-take inside each two-bar phrase (added 16 Dec after the review, so "With rubato" can be heard against the steady count): factors on each beat's speed, bars paired 1-2, 3-4, ...: 0.90, 1.04, 1.10 | 1.08, 1.00, 0.93 (held back at the start, moving on, easing at the end); the breaths below come on top; bar 72 keeps only its own slowing. Whole piece now about 5 min 3 s.

Breath sizes (factor on one beat's speed): 0.80-0.95. Stretch at the high points: bar 25 beats 1-2 (x0.90, x0.92), bar 26 beat 3 (x0.80), bar 41 beats 1-2 (x0.88, x0.92), bar 42 beat 3 (x0.82). The exact list is in `tools/make_tempo.py`.

Why 42: our reading of "Andante très expressif" for a dotted-crotchet beat (42 big beats = 126 quavers a minute). No source gives Debussy's own speed; we cite none.
