# Note Writer Book 6 "E, B, A♭, D♭ and F♯ major" (letters only), 22 Dec 2026

Generator: `nw6.py` (from nw5.py). Weeks: 1-2 E major (treble, bass), 3-4 B major + dotted quaver and semiquaver
(count 1 e + a), 5-6 A♭ major + triplets from week 6 (three quavers with a 3 in one beat, count 1 + a), 7-8 D♭ major
(same sound as C♯ major), 9 F♯ major treble, 10 F♯ major bass (same sound as G♭ major), 11-12 review weeks
(E treble, A♭ bass). 65 pages. E♯ is left out of every page (F♯ positions F♯ to C♯).

Rules kept: a line with triplets has no other subdivision and no straight quavers (one count fits every bar);
at most 10 notes and rests a line with five or six signs; "Draw the second note" starts its first bar after
the key signature and has five bars with five or six signs.

Build: `python3 nwfit.py letters 6`; `python3 check_lines6.py` (36 lines, 0 problems, 0 E♯/C♭); print with Chrome;
`python3 parts.py "<pdf>" <outdir> 6`; `python3 shelf_nw6.py "<Books - latest>/index.html" <outdir>/parts.json`.

Review: a fresh reviewer found no wrong key signature, answer, bar sum or colour count (about 90 notes and 40
intervals checked on the pages). Fixed: the count "1 + a" was given in triplet lines that also had straight
quavers (now kept apart); a notehead touching the first bar line on the six-sharp "Draw the second note";
certificate wording. Not reviewed again. Open for her: triplets counted "1 + a" while semiquavers are
"1 e + a" (same syllables, other places); the review weeks review E and A♭ only; some bars still close.
