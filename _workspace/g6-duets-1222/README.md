# G6 duets into the Collaboration tab, as G5 (kit, PREPARED, NOT applied)

Nightly rooms run, 22 Dec 2026 (board, For the Library: "G6 page: its tab Collaboration counts 0 ... bring G6 in step with G5", found by the Director 21 Dec 15:05). Source read in `AMEB Syllabus/Piano Syllabus 2026.pdf` (pdftotext), never from memory:

> Grade 6 (collaborative), printed p. 70: "In Grade 6, all collaborative repertoire options are for piano duet and must be selected from the following Manual Lists ... List C – Collaborative Piano: BIZET La poupée No 3 [Secondo]; FAURÉ Berceuse No 1 [Secondo]; RACHMANINOFF Thème russe No 3 [Primo or Secondo]; SCHUMANN Trauer No 6 [Secondo]. List D – Collaborative Piano: CORNICK Blues in F [Secondo]; GRAINGER Country gardens No 22 [Primo]; NORTON Mambo [Primo or Secondo]; PETER-HORAS Tabasco [Primo or Secondo]; POULENC Prelude 1st movement [Primo]"

The nine rows already have the right pieces and parts. Only their list and series were the wrong way round:

| | Before | After (as G5 since cb4ffc6 / kit 167b2c7) |
|---|---|---|
| the nine rows | `"l": "C"` / `"D"`, `"s": "Collab"` | `"l": "Collab"`, `"s": "Manual"` (chip "Manual list") |
| page tabs | List C 37, List D 47 (duets inside the solo lists), Collaboration **0** | List C 33, List D 42, Collaboration **9** |
| page `<noscript>` list | duets inside List C / D | own "List Collab — 9 pieces" section (as G5's) |
| `G6/data_g6_comp.js` (home search, timeline, recommend) | same rows | same change; header count line |

Not touched: `G6/data_g6.js` (marked DEPRECATED, loaded by no page), titles, composers, the page's code, the description (160 pieces stays true). The C / D origin of each duet is not kept in the data (G5 does not keep it either).

Checks:
- patch.py: 160 pieces, same pieces in the same order; counts A41 B35 C33 D42 Collab 9 in both files; each noscript section's heading count equals its items; the page outside DATA_G6 and `<noscript>` byte-equal.
- apply.sh on scratch git copies: one commit of the two files; a second run "Already applied."; an uncommitted change stops it; a changed piece row stops it; a change to the page's code still applies.
- Before / after in cloud Chromium 390 and 1280 (React 18, Babel 7, Tailwind browser build): tabs as above; after, List C / List D show no duet, Collaboration shows the nine with "Manual list"; 0 errors; no sideways scroll. Pictures: `Claude outputs/_nightly-1222/for-her/g6-collaboration-after-390.png`, `-1280.png`.
- Seen, not changed: at 390 px the tab word "Collaboration" is a little wider than its tab (cut at the edge); the live G5 page has the same today. The home search shows these rows as "List Collab", as it already does for G5.

The page is OPEN (public), so a run prepares and she applies. Her command:
`cd ~/Desktop/Piano\ Butler && bash _workspace/g6-duets-1222/apply.sh && git push`
