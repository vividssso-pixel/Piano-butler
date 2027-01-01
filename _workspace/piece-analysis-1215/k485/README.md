# Mozart, Rondo in D, K. 485: analysis and practice, HELD (Library room, 29 Dec 2026)

Her ask, 29 Dec 16:30: her scan (Acrobat link) + "make the analysis and practice"; 16:43: a clean score, not the dark one.
Pages: `analysis/mozart-rondo-d-major-k485.html` and `-practice.html` (noindex, nofollow; no link; no sitemap line). Nothing of her scan is in git or on the page: it is a modern edition.

## Sources
- Her scan (modern copy, 7 pages): every note, slur and dot typed from it. Left out: its fingering and its small italic loudness signs. Kept: the large ones (f 60, 64; p 66, 156, 158, 162; cresc. 157, 161; calando 164; pp 166).
- Cotta, Stuttgart 1871, ed. Lebert (public domain; Bayerische Staatsbibliothek bsb11134704, scans 5-11): compared note by note, all 167 bars, both hands, 1 Jan 2027 (two independent readers, one forwards, one backwards; same list; the main author zoomed bars 5, 41, 115, 120, 154). Every difference (we keep her copy, her 29 Dec "as in the score"): LH quaver 4 of bars 5 6 13 14 99 100 is B (ours A), of 75 76 is E (ours D); 41 last LH chord F natural (ours F sharp); 115 LH C natural (ours C sharp); 89 LH D a dotted crotchet (ours held the bar); 120 LH low A from beat 1 (ours beat 2); 154 LH D+G (ours G); 27 RH has a turn (ours none); 162 RH no small A (ours has one).
- Henle HN 895, preface and comments (PDF links in content.py SOURCES): all the history.
- The autograph (Morgan, Heineman MS 154): compared, every bar, both hands, 1 Jan 2027 (her 15:59 "match the original"; photographs opened in her Chrome; one fresh reader for all bars, the main author zoomed the 15 places where 1871 differs). Of those 15, the autograph agrees with ours in 14 (bar 41: no sign before F, so F sharp; 115 C sharp; 5 6 13 14 99 100 quaver A; 75 76 D; 89 D held; 120 A from beat 2; 27 no turn; 162 small A) and with 1871 in one: **154 LH D+G, now ours too**. Also changed: p added in 62 ("pia:"), pp of 166 moved from beat 3 to beat 1.
  Left as they are: 92 LH beat 2 may have C sharp too (ink blob; both editions print A E G); 32, 33 the natural over the turn is not written (obvious, A minor); 49 slur and 50 dots and slurs are not in the autograph (her copy's); 146 the three signs look like his tr without the wave (ours short trills); missing reminder naturals in 73, 110, 111, 113, 117, 139-143. Slurs and dots were checked only where ours plainly contradicted.

## Our choices
- Small notes on the beat, quick (as the little staff over bar 1 of her copy). 1871 writes them out as even quavers; the page says so.
- Speed 132, both times of the repeat, the slowings (`page.py` stretch), loudness (`notes.py` V), trills from the written note (21 notes).
- Bars 16, 53, 78, 90, 148 are cut after beat 1. Plan: A 1-20, B 21-59, Middle 60-94, A' 95-148, Closing 148-167.
- No royal talks.

## Build
`python3 engrave.py full && python3 engrave.py && python3 notes.py && python3 page.py <site>` (cloud: pip lilypond, mido). Tests: `../k545i/t-onepage.js`, `../onepage/t-line.js` with `order.json`.
Shared files changed, small and for long pieces: `onepage/lib.py` (own width on a phone and for joins, only when a page gives `maxw` / `maxj`), `onepage/topline.css` (`safe center`: a line longer than the screen starts at its left end),
`onepage/practice.css` (a long row of numbers wraps). Other pages are unchanged until they are rebuilt.

## Checks
- 2406 noteheads; LilyPond's MIDI = the table. Two proofreaders compared ours with the scan at 2.5x or more (bars 1-94 forwards, 167-80 backwards): no wrong note, octave or rhythm; slurs, dots and reminder signs corrected.
- Fresh reviewer on the words against `eng/heads.json`: 22 points, all changed (five C sharps in bar 155, eight-note pattern in 86-87, the chords of 22 and 24, Wrbna, bar 41, where the triplets start ...). The changed words were NOT reviewed again.
- t-onepage.js and t-line.js with real playback: see the commit message. t-line.js expects a one-row sticky line (62 px); on a wide screen this piece has two rows (100 px) on purpose, because 27 pieces do not fit in one.
- 29 Dec 18:24, her ear: "Whole piece" was silent on her Mac, one piece played. Cause: 3,400 notes were asked for at once (166 % of real time, measured in her Chrome). Now only the next four seconds (`onepage/engine.js`); test browser: sound in every second to the end.
- Not checked: anyone's ear, a real phone or iPad, Safari.

## Her call
- DECIDED, her 29 Dec 22:21 "as in the score" (her copy): bar 41, last left-hand note, is F sharp; the theme's small notes are quick, on the beat. Nothing to change: the page already plays both.
- Open: royal talks (none now).

## 31 Dec 2026, before the first student gets it (her 21:41, 21:53)
- Compared again with her scan, bars 1-167, both hands, by two new readers from 3x crops: no wrong, missing or extra note. Left on purpose: small notes round the trills have two beams (her copy three), some reminder signs.
- Changed: a sharp printed on C in the left hand of bar 115 (C natural stands in the bar before); nine sentences on the analysis page. The sound is the same, note for note.
- Every one of the 53 parts of the practice page played to its end with sound (test browser, 390 wide); visitor, phone, iPad and computer sizes. Real database: a visitor is refused, both active student links are let in. Not checked: a real iPad, Safari.
- Finger numbers: she asked (21:53). None are on the page. Not to be copied from her scan (a modern edition); the edition of 1871 has its own and is free to use.
- **After a rebuild (`page.py`) put two lines back before `</head>`: the lock (`lib/pb-lock.js`) and the calmer look (`lib/pb-piece.css`, `lib/pb-piece.js`).** aaeabb5b lost the second for a few minutes (never pushed alone); the next commit put it back.
- **Names of the parts, her 31 Dec 22:13-22:14 ("formal names"): Exposition 1-59, Development 60-94, Recapitulation 95-148, Coda 148-167** (were A, B, Middle, A', Closing). Source: W. E. Caplin's chapter on this piece (sonata form; recapitulation from bar 95; coda after the cadence of bar 148). `page.py` now puts the head lines (calmer look, lock) back by itself.
