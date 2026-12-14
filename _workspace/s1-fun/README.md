# Learn S1: a fun-pass sample (14 Dec 2026)

Director's note 14 Dec (her 18:52 "시작"; 14:48 "근데 지금 있는게 재밌지가 않아서"; 14:49 "응" to an S1 fun-pass sample; her idea about plants and classical music). Library room. **HELD**: `learn/s1-fun-preview.html` carries `noindex, nofollow`, no page links it, it is not in the sitemap; every GA event it sends has `held: true` and `page: 's1-fun'`. After her push: thepianobutler.com/learn/s1-fun-preview.html.

Not touched: learn/s1.html, learn/s1-preview.html (the page is built FROM it by `make-s1-fun.py`, which only reads it), learn/<id>-preview.html, learn/preview.html, books/read/index*.html, _workspace/period-styles/, learn/styles-*, the January print set. No new audio (the chapter's own Read & listen S1 is embedded as before).

## What the fun pass adds (the book rule kept: definitions short, like a dictionary)
| Where | What |
|---|---|
| Top | **A 15-second puzzle** (about 42 spoken words): which scale is hardest to play? Chopin taught C major last and B major first. Answered further down. |
| Top | **Moving picture** books/pictures/S-major.webp (the staircase with two half-height steps), then the chapter's dialogue as before and Listen (Read & listen S1, unchanged). |
| Key moment 1 | "The two short steps": a two-line dictionary box (semitone, tone) + books/pictures/P-semi.webp. |
| Try it 1 | **At the keys**: a small playable keyboard (C4-G5, the site's piano samples audio/piano, nothing fetched before a press, the key lit while it sounds) and three buttons: C to C; G to G on white keys only (one note sounds wrong; F is marked afterwards); G to G with F♯. "Which note sounded wrong?" opens the answer. |
| Key moment 2 | books/pictures/S-keysig.webp: the F♯ goes on the Doorkeeper's list = G major's key signature. |
| Try it 2 | **Any key**: opens the Scale finder over the page (`drills.html?tool=scale-finder&site=1&key=D&from=learn`, the pop-up the preview already has; no drills change). |
| Good to know | **Chopin's answer**: the hand on E F♯ G♯ A♯ B (three long fingers on black keys); C major flat, easy to read, hard to play evenly; "Puzzle solved." |
| True or not? | Two cards, guess True / Not true, then the evidence: "Listening to Mozart makes you smarter" (Not true: 1993, the 10-15 minute boost; Rauscher's own "no such claim"; 2010 meta-analysis of 39 studies) and "Plants grow better with kind words, wilt when insulted" (No good evidence: IKEA's 2018 school campaign; the true stranger part, Appel and Cocroft 2014). |
| End | Check it, Print it, the notes, as on s1-preview.html. |

Every fact: `SOURCES.md`. Fresh review: `review-s1-fun.md` (1 blocker, 7 fixes: all applied; see below).

## New moving pictures proposed (for _workspace/moving-pictures-1214/)
None were made in this run (the existing three fit). Worth making later, in the same look:
1. **G on white keys only**: the staircase from G; the step E-F drops to half height and F-G stays full, a red "wrong!" on F; F slides one key right to F♯ and both steps come right. (Would replace S-keysig at Try it 1's answer.)
2. **Chopin's hand**: a right hand settling on E F♯ G♯ A♯ B (long fingers on the black keys), then sliding onto C D E F G and going flat.
3. **True or not? flip card**: a card turning over to its verdict (could be a CSS flip instead of a picture).

## Review points applied (review-s1-fun.md)
- BLOCKER: Appel and Cocroft: the vibrations alone did not raise the chemicals; the plants defended more LATER, when real caterpillars fed. Reworded.
- Chopin: "called this the hand's natural place" → "chose this as the best resting place"; "Easy to read, he said" → the page's own statement; the hook "said" → "taught".
- Mozart: "folded and cut paper puzzles" → "puzzles where you imagine folding and cutting paper"; the answer split, "Then the newspapers got hold of it."
- G major: both wrong steps named (E-F short where a long one is needed, F-G long where the short one is needed).
- Hook cut to about 42 spoken words (about 15 s).
- Plants ending: "the plant doesn't mind your words, but your classmates do."
Not applied (optional notes): the 1998 Georgia classical CD for newborns; "both plants got the same water and light".

## Checks
`tests/check-s1-fun.js` (Chromium at 320, 412, 1280): no sideways scroll; no audio fetched before a press; keyboard 12 white + 8 black keys inside its box; G on white keys lights 67 69 71 72 74 76 77 79 in order and marks F after; Stop clears; both True or not? cards reveal with "You said"; the Scale finder pop-up opens on the right address; every event carries held / page; no page errors: ALL OK. The 412 px page looked at top to bottom. Not checked: a real phone, Safari, her ear; the embedded Listen and Check it iframes (unchanged from s1-preview.html).
