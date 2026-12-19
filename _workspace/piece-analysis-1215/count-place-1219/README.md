# Where the count word stands: below the staves or between them (measured, 19 Dec 2026)

Order: claude/director-queue-2026-12-18.md, P4. Nothing on the pages was changed: she picks.

Every counted beat of every practice page, drawn as the page draws it. "Free" = the orange label (24 x 22 px) placed half way between the staves,
in the middle of the beat, touches no note, beam, slur, dynamic or word. Bar lines are not counted.

| Piece | Beats | Free, computer (1280 px) | Free, phone (390 px) | Bars with a clash, computer (small 14 px label) |
|---|---|---|---|---|
| Mozart Minuet K. 2 | 72 | 100 % | 97 % | none |
| Für Elise | 317 | 92 % | 84 % | 13 of 104: the pickup, 3, 7, 17, 21, 40, 44, 54, 58, 84, 88, 98, 102 |
| L'arabesque | 68 | 76 % | 67 % | 10 of 33: 1, 2, 3, 5, 18, 19, 22, 24, 29, 33 |
| Clair de lune | 648 | 41 % | 34 % | 62 of 72 |
| Mozart Rondo K. 545 | 147 | 33 % | 26 % | 45 of 74 |
| Hot Cross Buns | - | one staff: the question does not arise | | |

Recommendation: stay below, on every page. Between works for three pieces and fails for two, and one habit on every page is worth more. The place below is not perfect either:
in Für Elise the label touches the Ped. signs, in L'arabesque the p of bar 1.

Pictures: `count-arabesque.png`, `count-fur-elise.png` (all numbers at once, to compare; the page shows one at a time).
Method: `shoot.js` (screenshots and beat places; run in an empty folder with a `p4` folder in it, the site on port 8778), `measure.py` (finds the ten staff lines, then the ink in the label).
Fourteen of the long pages' pictures were looked at with the boxes drawn on them.
