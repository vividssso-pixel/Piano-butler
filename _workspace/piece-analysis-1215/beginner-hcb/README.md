# Hot Cross Buns: the beginner piece analysis (nightly run 18 Dec 2026)

Brief: claude/decision-beginner-analysis-2026-12-16.md (her 16 Dec 18:12-19:08: Hot Cross Buns first, then Mary in three
notes). Director queue 16 Dec, next run 2. Page: `analysis/hot-cross-buns.html`, HELD (noindex, nofollow; no link; no
sitemap line).

## Build (cloud workspace or any machine with LilyPond 2.24+ as `pip install lilypond`)
    python3 engrave_hcb.py eng          # LilyPond -> eng/line1-4.svg (+ whole.svg, unused), notes.json, tune.ly
    python3 make_hcb_page.py eng <site> # -> <site>/analysis/hot-cross-buns.html (self-contained; plays ../audio/piano)
    python3 -m http.server 8777 -d <site> & node t-hcb.js http://localhost:8777 <shots dir>

## What the page holds (the Mozart model's frame made for beginners)
1. Title, the map (four boxes: same tune navy, the different line coral), the whole song as four lines (one bar each,
   our engraving, every notehead lit as it sounds), ▶ Listen first, Slow.
2. Know your piece (five points).
3. Rhythm: how to count it: ta (crotchet), ti-ti (two quavers), ta-a (minim); count 1 2 3 4, in line 3 1 + 2 + 3 + 4 +
   ('+' written, said "and"); ▶ Clap line 1 / line 3 with four clicks first, then a click on every beat; the count
   under each note lights.
4. Line by line: score, count, Listen / Slow, the notes as steps (high is high, long is long), plain words, fingers.
5. The whole song again: the map lit while it plays; "Same, same, different, same".
6. Practise it, one line at a time: (1) say and clap, (2) find the fingers: the next key glows on an on-screen
   keyboard, (3) play it slowly with the keys lit, (4) three in a row, then a star (kept on the device,
   localStorage `pb_hcb_stars`). One line for parents.
7. Words to know (9 cards), Check yourself (4), Sources.
GA4 (held: true, page: hot-cross-buns): hcb_listen, hcb_clap, hcb_practice, hcb_star, hcb_term.

## Facts and sources
- Tune and words traditional, public domain; written here in C, 4/4: E D C- | E D C- | C C C C D D D D | E D C-.
- "Long ago, street sellers sang it": Opie, The Oxford Dictionary of Nursery Rhymes, no. 84 (formerly a street cry,
  Poor Robin's Almanack 1733; Christmas Box, London, 1797), as listed in the Traditional Ballad Index
  (balladindex.org/Ballads/OpOx084.html, read 18 Dec 2026).
- Fingers: C five-finger position, thumb on middle C (C 1, D 2, E 3).

## Checks
- t-hcb.js, cloud Chromium 390 (touch) / 320 (touch) / 1280: ALL OK (noindex; no sideways scroll; 17 noteheads lit
  n0-n16 in order during Listen first, 10.7 s at crotchet = 92; line 3 lights map box 3 only; Slow 0.6; Stop clears;
  clap lights the counts; practice line 3: glow, wrong key message, finished; star after three, kept after reload;
  every term link has a card; no exam word; no page errors except googletagmanager blocked in the sandbox).
- Fresh reviewer: review-hcb.md (music correct; 3 blockers: "four lines" vs a two-row score, the 4/4 card, the Bar
  card: all fixed; points applied: count-in and clap per shown line, larger small text, tabs in one row and navy when
  chosen, "Normal speed", step 2 wording, "go down" for lines 1, 2 and 4, a caption under the steps, unsourced
  "most children" and the Handbook line out, "Words to know", the Beat card plays with clicks).
- Left: the count boxes sit under the staff from its left edge, not exactly under each notehead; in the Rhythm
  section at desktop width line 1 is drawn a little larger than line 3.

## For the Director
1. Fingers 3 2 1 (thumb on C, the five-finger position the brief names) vs the Music Box Book 1's 4 3 2 ("the three
   middle fingers"). Rec. 3 2 1 here.
2. No voiced Butler / Clara clip yet (the model pages have three); the tune itself is the Listen. Rec. add one short
   clip after her look, under the scene-goal rule.
3. Counting words ta / ti-ti / ta-a (the brief's) beside 1 2 3 4 / 1 + 2 +. Rec. keep both.

## 19 Dec 2026, morning: the beat, one map (MODEL.md section 9)
Still one page (her "핫크로스번은 빼도 돼"). The map is only at the top; at the end "What the whole song shows" and a ▶ that lights it (with the small bar when it is out of sight).
A beat row under every ▶; practice has the switches Beat, Click, Count, Count-in (Count on at the start); words open on the spot. t-hcb.js checks all of it.

## 19 Dec 2026, evening: the beat box no longer cuts words, finger numbers or the last bar line
Before, the box's sides stood just left of each notehead and its top and foot on the edge of the picture, so they ran through "Hot", "cross", "buns!" and the finger numbers.
- make_hcb_page.py: each side stands in the gap between two words (read from the engraving, so it holds for any font); the last one stands before the bar line; the box is 8 px taller at the top, 7 px at the foot;
  the count label sits below the words. onepage/ is not changed: this page no longer uses beats.py, only beat.js and beat.css.
- engrave_hcb.py: more room after 4/4 and before the bar line; lines 1, 2 and 4 are 67 mm wide (was 60), so beat 4 has a box of its own size. The notes, notes.json and the sound are unchanged.
- t-box.js (new): every beat on every score at 320 / 390 / 1280 with six fonts: no cut. Run it after any change to the engraving.
- The SVGs in eng/ are not kept in git; run engrave_hcb.py first.

## 21 Dec 2026: three small repairs, as on Mary's page
The count boxes change colour when they light; the map box stays lit for its whole line; the "find the fingers" glow rests while music plays. t-hcb.js checks all three. Score, notes and sound unchanged.
