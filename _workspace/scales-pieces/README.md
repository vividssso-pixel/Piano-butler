# The Scales book in nine pieces: ONE sample, No. 3 (Library, 10 Dec 2026 evening run; revised to the post guideline the same night)

Her 10 Dec 17:14 (moved to 20:45), relayed by the Director room: one sample, held (noindex, not in the sitemap, no card). The other eight are NOT built; after her OK each is one dict (PIECE) in make-no3-page.py and one page list in make-no3-pdf.py.

Nothing new is written: the rule, the three "Practise it like this" lines and the pictures are the book's own (printables/pdf/scales.pdf pp. 7-10: p. 7 right-hand rule, p. 8 left-hand rule and "Hands together", p. 9 instruction, pp. 7-8 circle line).

Files: printables/scales-seven-white-keys.html, printables/pdf/sheets/scales-seven-white-keys.pdf (book pp. 7-10 unchanged + a foot line and a QR to the page with ?from=pdf), printables/img/sheets/scales-seven-white-keys*.jpg (page pictures, C major keyboard crop). Download event item `scales-no3`; Scale finder link `drills.html?tool=scale-finder&key=F&from=scales-no3`; whole book `scales.html?from=scales-no3`.
Pin (prepared, not posted): _workspace/pins/scales-seven-white-keys/ (pin.png 1000x1500, pin.txt), all pins on _workspace/pins/index.html.

Build (cloud workspace: Playwright, Inter, pypdf, qrcode): python3 make-no3-pdf.py printables/pdf/scales.pdf printables/pdf/sheets/scales-seven-white-keys.pdf; pictures with pdftoppm (-r 110 page-N, -r 73.3 thumbnail of page 3; the keyboard crop from page 3 at 200 dpi); python3 make-no3-page.py <repo>.

Checked: book pp. 7-10 and the cut pages identical above the foot band (fresh reviewer, pixel compare); 112 + 16 finger numbers correct; every page sentence traced to the book; reviewer's 3 wording points and the foot-band position fixed; QR decoded; fonts embedded; page at 390/1280: no errors, no sideways scroll, one `download` per click.

## Revised to the post guideline (claude/post-guideline-2026-12-10.md, 10 Dec night run)
The page is now a post that is useful without the download: title in searched words; the answer first in words, then the fingers in a small table (with one line for what the dot means); See it (the book's C major keyboards, caption naming the thumbs); Do it now (5 steps, one hand at a time); What usually goes wrong (only the three the book names: F right hand p. 7, B left hand p. 8, hands together p. 8); This week (the book's own "one number a week", p. 1, and the circle line, pp. 7-8; no day-by-day split, the book has none); Hear it and check (Scale finder, key=F, from=scales-no3; its Up and down and tap-through buttons seen in the tool); Take it with you (the 4-page PDF, download event, and the whole book); Next (No. 2 and No. 4, not linked until they exist). About 550 words.
For each later number: fill the same PIECE keys; leave `wrong` or `week` empty when the book has nothing for them.
Fresh reviewer (did not write it), against pp. 7-10 as pictures, p. 1 and the Scale finder: 68 finger numbers in the post, about 48 sentences; 0 wrong fingers, notes or counts; 7 clarity points (e.g. "wobbly at first", "would land", F and B wording, the dot, which page the circles are on), all fixed.
Pin: pin.txt's description now opens with the post's first sentence; the image is unchanged.

## Revised guideline (rev. 22:45) and the front post (rooms run fired from the Director room, 10 Dec 23:00 Sydney)
- No. 3 gains: **Where this fits** (the five-step path, this step marked, link to the front post), **Why I teach it this way** (the draft paragraph in claude/her-teaching-reasons.md, word for word, not yet approved by her), **After the scale: the primary chords** (C major, left hand: I C E G 5 3 1, IV C F A 5 2 1, V7 B F G 5 2 1, from the Chords book No. 4 p. 11; "One note always stays" from p. 14; plain text, no link while Chords is held), and a "Back to the whole path" link. **Try it with a student / at home** left out: no words of hers for it yet. Title kept (her open question). About 850 words (guideline: 300-800).
- The Chords book shows only V7 (B F G), no plain V; so the post says "First I, V7, I. Then I, IV, V7, I." (her Hot Cross Buns line is I, V7, I). The guideline's "I, V, I" is a question for her.
- New `make-path-page.py` -> `printables/scales-to-chords-path.html` (noindex, held; working title): five steps in her order, one paragraph each, links to No. 3 and the Scales book, "coming" for the chords steps and the Chords book; the same Why paragraph.
- Fresh reviewer against Scales pp. 1, 7-10 and Chords pp. 1, 11-14 and her words: ~66 statements, 4 problems (G/F chords are not "the same three"; Step 4 wording drifted from her words; Chords list missed Nos. 5 and 8; one unsourced sentence), all fixed. Chromium 390/1280: no errors, no sideways scroll, no broken pictures.
