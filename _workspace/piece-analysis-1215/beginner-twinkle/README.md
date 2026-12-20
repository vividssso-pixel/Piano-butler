# Twinkle, Twinkle, Little Star: the third beginner piece page (nightly run, 21 Dec 2026)

Page: `analysis/twinkle-twinkle-little-star.html`, HELD (noindex, nofollow; no link from an open page; no sitemap line).
Brief: claude/decision-beginner-analysis-2026-12-16.md (order, number 3).

## Build
    python3 engrave_twinkle.py eng ../../musicbox/me6.json   # pip install lilypond; eng/ is not kept in git
    python3 make_twinkle_page.py eng <site>
    python3 -m http.server 8777 -d <site> & node t-twinkle.js http://localhost:8777 <shots dir>; node t-box.js http://localhost:8777
With me6.json the build stops if the tune or a finger is not the Music Box Book 1's. engrave_twinkle.py also counts what the page says (equal lines, rhythm, leaps, highest note).

## What differs from Mary
- Six lines of two bars, three of them different (1 = 5, 2 = 6, 3 = 4): the map is three rows of two, and there are three line sections and three practice tabs. "Lines 3 and 4" plays both.
- One rhythm for every line, so one clapping example. New words: leap (Handbook p. 128) beside step (p. 36).
- The hand moves one key up in lines 1 and 5 (1 on C, then 4 on G and 5 on A), as in the Music Box; "move your whole hand", as Handbook p. 128 says. The finger numbers on the practice keyboard follow the line.
- On a phone, a tap on the map shows only that line under the map while it plays.

## Sources (read 21 Dec)
- Words: Morgan Library record 85839: Rhymes for the Nursery, 1806, "the first printing of the words of The star by Jane Taylor (p. 10-11)".
- Tune: Baerenreiter preface (K. von Fischer) to Mozart's K. 265, read as a search extract, not the whole PDF: an anonymous theme, known in Paris at least from 1761; twelve variations.
- The printed page of 1761 was not seen. Pitches: the Music Box tune, which its notes say was compared with the ABC in "LaTeX for musicians" (mbox.py l. 237).

## Checks
- t-twinkle.js ALL OK, cloud Chromium 390 / 320 (touch) / 1280, real playback; t-box.js: 5184 boxes, no cut.
- A fresh reviewer: no blocker, 9 points, every note, finger and sentence right. 1, 2, 4 (said in words), 5, 6, 7 (in part), 8, 9 dealt with; not reviewed again.
  Left, the same on the other two beginner pages: in practice on a phone the score is off the screen while steps 1 and 3 play.
- Not checked: Safari, a real phone, anyone's ear.

## For the Director
1. Speed 88 (the Music Box's). Rec. keep.
2. Practice as ONE block (the open question of Mary's README). This page makes it three pages that would gain from it. Rec. yes.
