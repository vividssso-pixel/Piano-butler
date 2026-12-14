# Moving pictures for every chapter (14 Dec 2026)

Director's note 14 Dec 15:13, from her 14:00 "이거 넘 귀여운데 움직이는 그림. 이거 배우는 전체 다 그림이 움직이는 직관적인 게 있으면 좋겠다!" and her 14:02 "응" (every chapter's page top shows its core moving picture). Library room, nightly run. Nothing here is public: no page links to these files, none of them is in the sitemap, and every page carries noindex.

## What is here

| File | What it is |
|---|---|
| `inventory.md`, `inventory.json` | (1) Which moving pictures every Learn chapter page and every Read & listen chapter has, read from the files by `make-inventory.py` (frame counts: moving = more than one frame). |
| `scenes.md`, `scenes.json` | (2) The 41 chapter pages with no moving picture at the top, one scene each: reuse (36) or make (4). Made by `top-scenes.py`, which also holds her words each scene shows. |
| `plan.md` | (4) Per chapter and per clip: reuse the picture lesson's moving stage for that clip, or make a new scene; size S / M / L; the whole job's size. Made by `make-inventory.py`. |
| `deck-rule/` | (3) The deck rule, held: `deck-moving.js` + `deck-moving.css`, `patch_deck.py` (writes a COPY of learn/index.html, never the page itself), `make-stills.py` (the last frame of each picture as its still), `index-sample.html` (the held sample), `stills/` (70 stills, 1.6 MB), `check-deck.js`. |
| `make-h1-moving.py`, `h1-moving.src.html`, `treble.txt` | (5) The H1 sample, `learn/h1-moving-preview.html`. |
| `check-h1-moving.js`, `check-h1-play.js`, `record-h1.js`, `shots-for-her.js` | The sample's checks, recording and pictures. |

## (1) Inventory: the numbers (from the files)

- books/pictures: 82 pictures, all moving. books/read/pops: 217 moving stage pictures used by the held picture lesson (books/read/lesson.html) on 85 chapters; Read & listen (books/read/index.html) shows 36 moving and 335 still pop-ups.
- Learn: 73 chapter pages + learn/f8-preview.html. Moving picture at the top: 33. A still Handbook page at the top: 15 (S5, H3, H7, H8, H9, H10, M1, M2, M4, M5, F1, F5, F7, L4, L7). No picture at the top: 26 (the 25 open chapters P1-P10, T1-T12, B1-B3 show only the Read & listen player, and F8's preview).

## (2) A top picture for the 41 that have none

36 reuse a moving picture that already shows the chapter's core idea in her words (books/pictures P-*, R-* for the open chapters; the picture lesson's first stage for the locked ones). 4 need making:
- **P10** the keys between C-E (three: major, bright) and C-E♭ (two: minor, dark), counted as they light ("Three keys between, a major third. Two keys between, a minor third.").
- **M1** in C, the D chord's F♯ (the guest, coral) pushes up one key into G, then home to C ("a sharp guest pushes up one key, into the next chord").
- **M2** C, F, F minor: its A♭ sighs down one key to G, then C ("its flat sighs down one key").
- **F8** pluck, push, strike: harpsichord quill, clavichord tangent, piano hammer; soft and loud only on the piano (Handbook p. 148).
L7's reuse (LS-L7-0) is a list of slips more than a picture: it could be made later as one slip at a time.
Putting a picture on an OPEN chapter page (P, T, B) changes a public page: her yes first.

## (3) Deck rule (held)

Each open card face gets its picture as a still (the picture's LAST frame: the whole idea drawn); when at least half of a card is on screen its image switches to the moving picture, and back to the still when it leaves (IntersectionObserver, thresholds 0 and 0.5). prefers-reduced-motion, or no IntersectionObserver: stills only. The big number is hidden on a card with a picture; the corner numbers stay. Locked cards stay card backs (their face, picture included, comes with the card's opening).
Checked (`check-deck.js`, cloud Chromium, the sample served from the repo's own files): 24 open cards with a picture (P10's is to be made) at 412 and 1280, scrolled to 0 / 700 / 1500 px: every card at least 55 % on screen moving, every card under 45 % still, the visible ones loaded; with reduced motion none moves; no sideways scroll, no page errors.
To apply later (hers): `python3 make-stills.py ROOT stills-needed.json books/pictures/still` and `python3 patch_deck.py ROOT learn/index.html /books/pictures/still/ /` (in that order), then look at the deck at 390 and 1280.

## (5) The H1 sample: learn/h1-moving-preview.html

Held (noindex, nofollow; no link; no sitemap line). After her push: thepianobutler.com/learn/h1-moving-preview.html.
The page plays the Read & listen chapter H1's own five clips (books/read/audio/H1, unchanged; the lines and times read from books/read/index.html by `make-h1-moving.py`, nothing written there) with a player of its own, and shows a moving picture drawn in the page for every key moment, in time with the words (audio.currentTime, every frame). 11 scenes, one idea each:

| Clip | Time (s) | Scene | Words it follows |
|---|---|---|---|
| 1 | 3.3-13.0 | C, E, G go down together; Clara's elbow (many keys, pale); back to three | "Press three or more notes at once ... a chord" |
| 1 | 13.0-20.3 | C, E, G drop in as three layers | "three notes stacked one above the other, like the layers of a cake" |
| 1 | 20.3-33.2 | play / skip / play; root C (23.2), skip D, 3rd E (25.9), skip F, 5th G (28.2); the piano's C E G C pressed on its notes (29.71-31.57) | "Remember: play one, skip one, play one ..." |
| 1 | 33.2-39.4 | E G B on three lines, F A C in three spaces | "three lines in a row, or three spaces in a row" |
| 2 | 0.1-18.0 | solid (together), broken (one at a time), arpeggio over two octaves; then the piano: solid 10.12, broken 11.57-12.81, arpeggio C4-C6 13.43-17.15 (pitches measured from the clip) | "Played together, a chord is solid ..." |
| 2 | 18.0-25.9 | three cards, a C E G cake in each: accompaniments, arpeggios, chord names; "all triads" at 23.03 | "Left-hand accompaniments ... all triads" |
| 3 | 0.1-18.1 | G root; skip A, ?; skip C, ?; "Pause and try" through the pause (6.68-9.68); B and D only when Clara says them (9.89, 10.15); C E G's shape slides up onto G B D (12.4-13.6) | "Start on G ..." / "G, B, D ... just moved up" |
| 4 | 0.1-19.7 | three chords on the staff (D F A; D E G; D G C); lines, then spaces glow; "?" and "Pause and try"; chord 1 ringed with D F A in its spaces (11.5-12.7); chord 2's second (14.8), chord 3's fourths (16.6) greyed | "Which one has its notes all on lines, or all in spaces ..." |
| 5 | 0.1-8.45 | fingers 1, 3, 5 on C E G, pressed with the piano (0.54, 3.73); the hand slides to D F A | "Thumb on C ... Slide your hand to any white key" |
| 5 | 8.45-21.4 | C, E, G, hold; then the waltz's five notes light in time (15.44, 17.30, 17.92, 18.54, 19.16) and the top G is held | "simply climbs the C triad: C, E, G, then holds the top" |
| 5 | 33.0-41.4 | a three-layer cake over every white key, C to B, one after another, with its keys lit | "build a triad on every white key" |

No pop before its words, and no answer before the pause ends. Words and metaphors only from the chapter's own lines (the cake, play one skip one play one, Clara's elbow); the look of H-triad / LC-H1-0 (navy, coral, cream and peach layers; Playfair italic captions). The treble clef is Noto Music's outline (glyph_paths.json of the reference sheets), so no music font is needed. prefers-reduced-motion: the scenes change in time without tweening or the pop.
Checked: scripts compile; `check-h1-moving.js` in Chromium at 412 and 1280: 34 moments drawn (pbShow), each the scene the list says, every shape inside the picture's box, no sideways scroll, no page errors (ALL OK); `check-h1-play.js` real playback at 412 (clips 1, 3, 5 played through, 194 samples every 0.5 s): the scene on screen is the list's at every sample (ALL OK); a screen recording with its sound checked frame by frame at 27.9 s and 28.45 s (G lights at 28.2 s): within 0.3 s; every moment looked at.
Not checked: a real phone or Safari (Chromium only in the cloud).
