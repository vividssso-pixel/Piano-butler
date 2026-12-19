# Every reference sheet on one page (Library, nightly run 19 Dec 2026)

**Two parts.** Part 1 (995ae15) = queue item 7 (a)-(h), (l), described below. **Part 2** (the next commit) = 7 (i)-(k), (m)-(r), her 16:20-16:41; it
replaces some titles in the table below: `sheets.py` is the list that counts. 26 sheets, 26 pages (were 21 sheets, 28 pages); numbers in `counts.md`.

## Part 2 (`engrave2.py`, `build2.py`; run build.py, then engrave2.py, then build2.py into the same folder, then print.js, pages.py)
- Keys: major | signature drawn | relative minor on one line; the names link to the 28 open key pages (C♭ major and A♭ minor have none).
- Scale patterns (new address scale-patterns.html), Intervals (intervals-chart.html), Every scale. The fingering chart prints finger numbers only
  (read with pdftotext), so the notes sheet does not repeat it.
- Chords in a key, Inversions and figured bass, Chord symbols: every chord drawn. The Handbook has no table of the triads of a minor key; III+ and vii°
  follow from the harmonic minor (its p. 90 gives i, iv, V).
- Form (18 plans, nothing dropped) and Texture; Kinds of pieces (23 + 16 dances); Periods and composers (36, all dated).
  Rachmaninoff is Romantic here and on Styles in between (the Composers sheet had him Modern), as the app's own composer list.
  Keyboard row: harpsichord to 1770, fortepiano to 1830 as the app's timeline (MTL_KEYS); "the piano grows" to about 1880 and the modern grand are ours.
- Withdrawn, kept on disk: Technique, Aural (her 16:39) and Words about music (her 16:34: its only page was the one she dropped; its first page had been
  empty and left out since 10 Dec). See `withdrawn` in build-inventory.py.
- Redirects: scales-and-intervals-chart, form-and-texture, composers-by-period (+ the two of part 1).
- Dances, forms and living composers were also checked on the web on 19 Dec (dance types: lumenlearning.com Suite, wmich.edu Baroque Dances, berliner-philharmoniker.de
  Mazurka; sonata-rondo: openmusictheory; Pärt and Reich: 2026 news pages).
- Reviews: `review2.md` (3 blockers, 43 points: blockers and most points fixed), `review3.md` (a third reader: no blocker; numbers checked; six small fixes made after it, not re-read).
- Left: lone last words, the empty right third of Scale patterns and Texture rows, keys' 8 rows against 7, the page box "1".
- engrave2.py needs two fonts: Inter 800 and 500 from @fontsource/inter saved as TTF with the family names InterKitExtraBold / InterKitMedium in ~/.fonts.

## Part 1

Her 19 Dec 16:16-16:19; claude/director-queue-2026-12-18.md item 7. All pages stay HELD (noindex, nofollow; cards hidden; not in the sitemap).

## What it makes: 15 one-page A4 sheets (from 9 old ones)
| PDF | Title | Page | Was |
|---|---|---|---|
| staff-and-notes | The staff and the clefs | staff-and-clefs | page 1 of staff-clefs-and-note-values |
| rhythm | Notes, rests and rhythm | notes-rests-and-rhythm | its page 2 + rhythm-terms, redrawn |
| signs | Signs: staff, repeats, ornaments | music-signs-and-symbols | Signs, 2 pages, regrouped |
| signs-loud-soft-touch | Signs: loud, soft, touch, pedals | music-signs-dynamics-touch-pedals | " |
| ornaments | Ornaments | ornaments-chart | redrawn |
| how-to-play | Words for speed and loudness | italian-music-terms | page 1 |
| words-touch-mood | Words for touch and mood | italian-words-for-touch-and-mood | page 2 |
| scales-and-intervals | Scale patterns and intervals | scales-and-intervals-chart | page 1 |
| every-scale | Every scale, note by note | notes-of-every-scale | page 2 |
| chords / kinds-of-chords | Chords / Kinds of chords | chords-chart / kinds-of-chords | pages 1 / 2 |
| instruments / instrument-ranges | Instruments / Instrument ranges | instruments-of-the-orchestra / instrument-ranges | pages 1 / 2 |
| periods / styles-in-between | Periods / Movements and styles | periods-of-music / movements-and-styles | pages 1 / 2 |

staff-clefs-and-note-values.html and rhythm-terms.html are small redirects to the new pages. Time signatures is unchanged (her 16:18).
scales-seven-white-keys.pdf (4 pages) is a cut from the Scales book for a post, not a reference sheet: left as it is.

## How it is drawn
- `engrave.py`: 37 small examples by LilyPond 2.25.12 (`pip install lilypond`; Emmentaler, SIL OFL), our own music -> `engraved.json`.
- `notes.py`: the note-and-rest table on one grid: one size, head in the second space, stems 3.5 spaces (4.25 and 5 for three and four
  flags, LilyPond's own lengths), each rest at its height (semibreve rest under line 4, minim rest on line 3, breve rest between 3 and 4).
- `build.py <repo> <out>`: the pages; template and foot from `../reference-sheets-1214/make-ref-sheets.py`. `src/` = the app's print of
  the sheets whose words did not change (drills.app.js md5 3ad2344c). drills.src.html is not touched. The app's own print still shows the old sheets.
- `print.js <out> pdf <fonts.css>`: A4 PDFs + checks. The HTML must be served (http://localhost:8766/_out/): **from file:// the browser
  refuses the fonts, which is why older sheets' titles printed in a fallback serif.** Titles here are Playfair Display.
- `pages.py <repo>`: PDFs, pictures, inventory.json, pages, redirects, hidden shelf cards, the viewer's list. `t-pages.js <url>`: the checks.
- The title's staff lines are plain bars (the old gradient showed as a solid pink band in the site's viewer).

## Facts
Handbook pp. 40-46 (notes, rests, dots, ties, triplets, off the beat), 54-55, 70-73 (ornaments), glossary (duplet, quintuplet, sextuplet).
AMEB 2026 Manual, Music Craft, also names the septuplet; the Handbook has no entry for it or for the quadruplet, so they are not on the sheet.
Not from the Handbook (standard practice): appoggiatura = two-thirds of a dotted note; in Bach the upper-mordent sign is a short trill from
the note above (his 1720 table); tied notes in the spread chord.

## Checked (part 1)
print.js: 15 sheets, 1 page each, nothing cut or wider. t-pages.js ALL OK at 390 / 1280 (23 pages, viewer, redirects, shelf, links).
Fresh reviewer (review.md; he saw the build before the fixes): 3 blockers and 27 points; the blockers and most points fixed
(clef cut, 1st/2nd time bars without a repeat sign, tremolo stem). NOT reviewed a second time. Left: the page box "1"; a lone last card on Signs;
the tremolo card draws one of its two kinds (the Ornaments sheet draws both); short last lines. Not checked: a real print, Safari, a real phone.

## Not done
lib/pb-measure.js still lists the two old page names (all marked closed, so nothing shows): run `list-bands-1210/make-bands.py . --write` when the sheets open.
Replaced pictures (img/sheets/*-page-2.jpg, staff-clefs-and-note-values-page-1.jpg, rhythm-terms-page-1.jpg) are kept: removable with her yes.

## Part 3: no item twice (her 19 Dec 17:11; Director's note 17:12)
`overlap.md` = the table (what moved where, what is left on purpose, notes for the sheets not touched). Run order now: build.py, build2.py, engrave3.py, **build3.py** into the same folder, print.js, `pages3.py <repo> <pdf dir>`; `audit.py <html dir>` lists heads that stand on two sheets.
- 25 sheets. Changed: both Signs, both Words, Scale patterns, Related keys and modes (now built here), Inversions, Form, Kinds of pieces, Styles in between, Instruments (with the ranges; `instrument-ranges.html` is a small redirect, its PDF and pictures kept). Small fixes: Intervals, Chords in a key (heading), Chord symbols (the double flat stood on the B).
- Not changed: the three sheets she said OK to (The staff and the clefs, Notes, rests and rhythm, Time signatures), Ornaments, Keys, Every scale, Texture, Periods. The pages of The staff, Time signatures and Ornaments only show the new names under "More single pages".
- build.py no longer draws a page number (her 17:07). The one kit leaves rebuilt sheets as they are.
- Do not run pages.py again: it would bring back the old cards. pages3.py never writes an open page.
- Not from the Handbook (standard practice): repeat the bar, D.S. al Fine, the bracketed accidental, overture, arabesque, intermezzo, cadenza, reprise, interlude, jazz, composers' dates, viola's treble clef.
- Fresh reviewer (all 22 pictures, hertz and order of bars worked out again): 7 blockers, 6 fixed as he asked; Form's colours explained in words, not recoloured. Most smaller points taken. NOT reviewed a second time.
- Left: Time signatures is still the app's print (fallback title font, last line of 7/8 broken), as she approved it; the Signs words D.C., D.S., una corda have no guide to saying them on any sheet.
- Not checked: a real print, Safari, a real phone.
