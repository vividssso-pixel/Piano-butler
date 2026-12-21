# G5 series fix, both copies (kit, PREPARED, NOT applied)

Director's note 21 Dec 2026 14:30 Sydney (her 14:27 "고쳐줘"). Source, read in `AMEB Syllabus/Piano Syllabus 2026.pdf` (pdftotext), never from memory:

| Piece | Was | Now | Syllabus |
|---|---|---|---|
| BENJAMIN, A. March (List D) | Anthology | AustAnth | printed p. 67 (PDF p. 46): "From AMEB Piano Australian anthology (Fifth – Eighth Grades) (2001)" |
| EAGLES, M. Pastorale (List D) | Anthology | AustAnth | same |
| GRIEG Norwegian dance No 2; MOSZKOWSKI Spanish dance No 2; SCHUBERT Kindermarsch; SCHUMANN Gartenmelodie (Collab) | List C | Manual | printed p. 68 (PDF p. 47): "all collaborative repertoire options are for piano duet and must be selected from the following Manual Lists" (List C – Collaborative Piano) |
| CORNICK Ringing the changes; CORNICK Conga; MILNE Mulga Bill; RAVEL Petit poucet (Collab) | List D | Manual | same (List D – Collaborative Piano) |
| MOSZKOWSKI Spanish dance No 2 | no part | [Primo or Secondo] | p. 68 |
| CORNICK Ringing the changes | no part | [Secondo] | p. 68 |

Already live in `G5/data_g5_1.js` (home search): the Collab rows and the two parts (cb4ffc6, pushed by her 21 Dec ~14:35). This kit adds AustAnth there and brings the page's inline copy (`G5/piano-repertoire_g5.html`: DATA_G5 rows and the `<noscript>` list) in step. Only data lines change (2 in the data file, 12 in the page); the page's code is untouched, so the series-chip work on the same page does not collide.

Checks: 168 pieces before and after in both files; lists A 41, B 33, C 38, D 48, Collab 8 unchanged; the two copies agree on list and series row by row (composer spellings already differ in 17 rows, e.g. "BURGMÜLLER, J." / "F.": counted, not changed). apply.sh on scratch git copies: one commit of the two files; a second run says "Already applied."; an uncommitted change stops it; a commit to the page's code first still applies. G5 page before / after in cloud Chromium 390 and 1280: the Collaboration tab shows "Manual" in place of "List C" / "List D", the parts appear, the tab counts stay 41/33/38/48/8.

Her command: `cd ~/Desktop/Piano\ Butler && bash _workspace/g5-series-1221/apply.sh && git push`
