# Mary Had a Little Lamb on three notes: the second beginner piece page (nightly run, 20 Dec 2026, evening)

Page: `analysis/mary-had-a-little-lamb.html`, HELD (noindex, nofollow; no link from an open page; no sitemap line).
Brief: claude/decision-beginner-analysis-2026-12-16.md (her 16 Dec 18:16 "메리해더리틀램 3개음으로만", 19:08 "미미미로 해도돼").

## Build
    python3 engrave_mary.py eng [../../musicbox/me2.json]   # pip install lilypond; eng/ is not kept in git
    python3 make_mary_page.py eng <site>
    python3 -m http.server 8777 -d <site> & node t-mary.js http://localhost:8777 <shots dir>; node t-box.js http://localhost:8777
With me2.json the build stops if the tune is not the Music Box Book 1 tune.

## The same as Hot Cross Buns, and what differs
Made from ../beginner-hcb/make_hcb_page.py (19 Dec) with the shared onepage/beat.js, beat.css, tempo.js. Different here:
- four lines of two bars (E D C D, E E E - / D D D -, E E E - / E D C D, E E E E / D D E D, C - - -); 4/4 stands once, at the start;
- bar 4 stays on E; the page says the full song goes up to G;
- new value: semibreve, "ta-a-a-a" (the Handbook has the name and the 4 beats, p. "Head, stem, flag" chapter; the spoken word is ours, after ta-a); no quavers;
- the beat box knows the bar line in the middle and stands beside the hyphens of "Ma-ry", "lit-tle";
- three small repairs Hot Cross Buns does not have yet: the count boxes light; the map box stays lit for its whole line; the "find the fingers" glow rests while music plays.

## Sources (read 20 Dec)
- Words: S. J. Hale, Poems for Our Children, Boston 1830 (Internet Archive record of the Boston Public Library copy: "first book appearance"). Who wrote the first verses is disputed (Roulstone); the page names the book only.
- Tune with words: Carmina Collegensia, Ditson, Boston, c1868, p. 153, "1st known printing" in James Fuld's pencil note (Morgan Library record 311190). The page itself was not seen.
- Edison, 1877: Library of Congress, History of the Cylinder Phonograph (August or December 1877).
- The bar "E G G" of the full song: as in the Music Box's note on its source (mbox.py l. 200); no printed source seen.

## Checks
- t-mary.js, cloud Chromium 390 / 320 (touch) / 1280, real playback; t-box.js: 6336 boxes, no cut.
- A fresh reviewer: no blocker, 15 points; 1, 3, 4, 5, 6, 7, 9 (in part), 10, 14, 15 dealt with, not reviewed again.
  Left, the same on Hot Cross Buns: the play buttons of practice step 3 stand about a screen below the score on a phone; "Listen first" stands below the score; "At speed" / "hold to run"; "↑ Map" can cover something.
- Not checked: Safari, a real phone, anyone's ear.

## For the Director
1. Speed 96 (the Music Box's). Rec. keep.
2. "ta-a-a-a" for the semibreve. Rec. keep, unless she says another word in lessons.
3. Both beginner pages: practice as ONE block like the other pieces (MODEL.md section 12). Rec. yes, one job for both after her look.
