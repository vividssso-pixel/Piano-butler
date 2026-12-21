# G4 Australian anthology rows on the page (kit, PREPARED, NOT applied)

Nightly rooms run, 22 Dec 2026 (board, For the Library: "G4: data_g4.js has 3 List C pieces Aust Anthology; the G4 page's own inline list has none", found 21 Dec 14:26). Source read in `AMEB Syllabus/Piano Syllabus 2026.pdf` (pdftotext), never from memory:

> Grade 4, List C (printed p. 64): "From AMEB Piano Australian anthology (Preliminary – Fourth Grade) (2003): EDWARDS, R. Emily's song; JUN YU, J. The puppet; LEEK, S. As you like it"

No other Grade 4 list has Australian anthology pieces.

| Copy | Before | After |
|---|---|---|
| `G4/data_g4.js` (home search) | has the three rows (s "Aust Anthology") | unchanged |
| `G4/piano-repertoire_g4.html`, `<noscript>` list and meta description | already List C 56, 156 pieces | unchanged |
| `G4/piano-repertoire_g4.html`, inline `DATA_G4` (what a visitor sees) | List C **53** (the three missing) | List C **56**: the three rows copied byte for byte from data_g4.js, after List C's Series 17 rows |

Only data lines change (5 added: one comment, three rows, one blank); the page's code outside the DATA_G4 block is checked unchanged by patch.py.

Checks:
- Compare of the two copies: before, the only rows that differ in content are these three (15 more differ only in composer spelling, e.g. "HUMMEL, J." / "J.N.", "MUSORGSKY, P." / "MUSSORGSKY, M.": counted, not changed, as with G5); after, list x series counts equal in both copies.
- apply.sh on scratch git copies: one commit of the page only; a second run says "Already applied."; an uncommitted change stops it; a changed piece row stops it.
- Before / after in cloud Chromium 390 and 1280 (React 18, Babel standalone 7, Tailwind browser build): tabs List A 49, B 51, C 53 -> 56; the three cards appear with the chip "Australian Anthology"; 0 errors; no sideways scroll. Pictures: `Claude outputs/_nightly-1222/for-her/g4-listC-after-390.png`, `-1280.png`.

The page is OPEN (public), so a run prepares and she applies (board rule). Her command:
`cd ~/Desktop/Piano\ Butler && bash _workspace/g4-anthology-1222/apply.sh && git push`
